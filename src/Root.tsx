import React from 'react';
import {Composition} from 'remotion';
import {TownS} from './towns/Full';
export const Root: React.FC = () => <Composition id="TownS" component={TownS} width={1080} height={1920} fps={30} durationInFrames={1265} />;
