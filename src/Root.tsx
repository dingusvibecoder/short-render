import React from 'react';
import {Composition} from 'remotion';
import {Deck} from './deck/Full';
export const Root: React.FC = () => <Composition id="Deck" component={Deck} width={1080} height={1920} fps={30} durationInFrames={812} />;
