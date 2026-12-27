import React from 'react';
import {Composition} from 'remotion';
import {Bill} from './bill/Full';
export const Root: React.FC = () => <Composition id="Bill" component={Bill} width={1080} height={1920} fps={30} durationInFrames={556} />;
